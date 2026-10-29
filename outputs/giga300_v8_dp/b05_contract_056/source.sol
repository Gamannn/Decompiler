pragma solidity ^0.4.24;

contract EtherFees {
    event EventWait(bool condition);
    event EventExtend(uint256 endTime);
    event EventEnd(uint256 endTime, bool submitted, uint256 payRate);
    event EventSwap(uint256 endTime);
    function getAccountBalance(address account) public view returns (uint256);
    event Mint(address account, uint256 value, uint256 balance);
    uint256 constant MAX_UINT256 = 2**256 - 1;
    uint256[10] private ratios = [
        100,
        100,
        100,
        100,
        100,
        100,
        100,
        100,
        100,
        100
    ];
    uint256[10] private limits = [
        1 ether,
        10 ether,
        100 ether,
        1000 ether,
        10000 ether,
        100000 ether,
        1000000 ether,
        10000000 ether,
        100000000 ether,
        1000000000 ether
    ];
    uint256 private _totalSupply;
    uint256[] private balances;
    uint256[] private allowances;
    uint256 public submitted;
    uint256 public tier;
    string public name = "Ether Fees";
    uint8 public decimals = 8;
    string public symbol = "ETHF";
    bool public swap = false;
    bool public wait = true;
    bool public extended = false;
    uint256 public endTime;
    uint256 private _startTime;
    uint256 private _payInterval;
    uint256 public payRate;
    uint256 private _balance;
    uint256 private _feesPaid;
    uint256 private _feesOwed;
    uint256 public balanceMinusFeesOutstanding;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    address public foundation = 0x0000000000000000000000000000000000000000;
    address public owner = msg.sender;
    address public dev = 0x0000000000000000000000000000000000000000;
    event Transfer(
      address indexed from,
      address indexed to,
      uint256 value
    );
    event Approval(
      address indexed owner,
      address indexed spender,
      uint256 value
    );
    modifier onlyPayloadSize(uint numwords) {
       assert(msg.data.length == numwords * 32 + 4);
       _;
    }

    function () payable public {

        require(
            msg.sender != address(0) &&
            tier != 5 &&
            !swap &&
            wait
        );

        uint256 feesPaid = payFees();

        _mint(msg.sender, msg.value);

        emit Transfer(this, msg.sender, feesPaid);
        emit Transfer(this, address(this), feesPaid);
    }
    function _mint(address account, uint256 value) internal {
      if (value <= 0) { revert(); }

      submitted += value;

      uint256 previousBalance = balanceOf[account];
      balanceOf[account] = add(balanceOf[account], value);
      _totalSupply = add(_totalSupply, value);
      emit Mint(account, value, getAccountBalance(account));
    }
    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
      c = a + b;
      require(c >= a);
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
      allowance[msg.sender][_spender] = _value;
      emit Approval(msg.sender, _spender, _value);
      return true;
    }
    function totalSupply() external view returns (uint256) {
      return _totalSupply;
    }
    function restart()
    public
    {
        require(wait && now >= endTime);

        _feesOwed = address(this).balance * 2000 / 10000;

        payFees();

        endTime = now + 1 days;
        startTime();
        resetState();
    }
    function startTime()
    internal
    {
        _startTime = endTime;
        endTime += 1 days;
        _payInterval = endTime;
        endTime += 1 days;
        endTime += 1 days;
        endTime += 1 weeks;
        payRate = 0;
    }
    function resetState()
    internal
    {
        swap = false;
        wait = true;
        extended = false;
        endTime = _startTime + 1 years;
        submitted = 0;
        tier = 0;
        balanceMinusFeesOutstanding = 0;
        _feesPaid = 0;
        _feesOwed = 0;
        _balance = 0;
    }
    function transferFrom(
      address _from,
      address _to,
      uint256 _value
    )
      public
      returns (bool success)
    {
      uint256 allowanceCheck = allowance[_from][msg.sender];
      require(balanceOf[_from] >= _value && allowanceCheck >= _value);
      balanceOf[_to] += _value;
      balanceOf[_from] -= _value;
      if (allowanceCheck < MAX_UINT256) {
        allowance[_from][msg.sender] -= _value;
      }
      emit Transfer(_from, _to, _value);
      return true;
    }
    function payFees()
    public {

        _updateState();

        uint256 feesDue = (submitted - _feesPaid) * 530 / 10000;

        _feesPaid += feesDue;
        _feesOwed = 0;
        balanceMinusFeesOutstanding = 0;

        if(feesDue > 0){
            foundation.transfer(feesDue / 2);
            owner.transfer(feesDue / 4);
            dev.transfer(feesDue / 4);
        }

    }
    function _updateState()
    internal
    {

        if(now >= endTime && !swap){

            if(wait){

                endTime += _payInterval;
                return;
            }

            swap = true;
            endTime = now + 1 days;
            return;
        }

        if(swap){

            if(now >= endTime){

                endTime = now + 1 days;
                return;
            }

            uint256 outstanding = balanceMinusFeesOutstanding;

            if(outstanding > 0){

                uint256 feesDue = outstanding * 530 / 10000;

                _feesPaid += feesDue;
                _feesOwed = 0;
                balanceMinusFeesOutstanding = 0;

                if(feesDue > 0){
                    foundation.transfer(feesDue / 2);
                    owner.transfer(feesDue / 4);
                    dev.transfer(feesDue / 4);
                }

            } else {

                endTime = now + 1 days;
                return;
            }
        }
    }
    function changeFoundation (address _receiver)
    public
    {
        require(msg.sender == foundation);
        foundation = _receiver;
    }
    function changeDev (address _receiver)
    public
    {
        require(msg.sender == dev);
        dev = _receiver;
    }
    function changeOwner(address newOwner) public {
        require(msg.sender == owner);
        owner = newOwner;
    }
    function transfer(address _to, uint256 _value)
    public
    returns (bool success)
    {
        require(balanceOf[msg.sender] >= _value);

        checkState();

        if (_to == address(this)) {

            require(wait);

            if (swap && balanceMinusFeesOutstanding == 0) {

                swap = false;
                endTime = submitted;
                emit EventSwap(endTime);
            } else if (tier == 5) {

                swap = false;
                endTime = _startTime;
                emit EventSwap(endTime);
            } else {

                endTime = submitted;
                emit EventEnd(endTime, submitted, payRate);
            }

        } else {

            balanceOf[msg.sender] -= _value;
            balanceOf[_to] += _value;
            emit Transfer(msg.sender, _to, _value);
            msg.sender.transfer(_value * 530 / 10000);
        }

        return true;
    }
    function checkState()
    private
    {

        if (now < endTime) {

            if (!wait && !extended) {

                extended = true;
                endTime = submitted;
                emit EventExtend(endTime);
            } else if (tier == 5) {

                extended = true;
                endTime = _startTime;
                emit EventExtend(endTime);
            } else {

                endTime = submitted;
                emit EventEnd(endTime, submitted, payRate);
            }
        } else {

            if (wait) {

                wait = false;
                endTime = 0;
                emit EventWait(false);
            }

            if (extended) {

                endTime = submitted;
                emit EventEnd(endTime, submitted, payRate);
            } else {

                endTime = submitted;
                emit EventEnd(endTime, submitted, payRate);
            }
        }
    }
    function currentTier()
        public
        view
        returns (
            uint256
        )
    {
        if(tier == 5){
            return 5;
        }else{
            return tier + 1;
        }
    }
    function leftInTier()
        public
        view
        returns (
            uint256
        )
    {

        if(tier == 5){
            return 0;
        }else{
            return balances[tier] - submitted;
        }

    }
}

