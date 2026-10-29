pragma solidity ^0.4.18;

contract ShitToken {
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    address public owner;
    uint256 public earnedEthWei;
    uint256 public soldShitWei;
    uint256 public nextRoundReserve;
    address public bank1;
    address public bank2;
    uint256 public bank1Val;
    uint256 public bank2Val;
    uint256 public bankValReserve;
    IcoState public icoState;
    enum IcoState { NOT_STARTED, IN_PROGRESS, ENDED }
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () payable external {

        uint256 ethWei = msg.value;
        uint256 halfEthWei = ethWei / 2;
        uint256 reserve = ethWei + bankValReserve;
        if(icoState != IcoState.IN_PROGRESS || soldShitWei >= reserve / 2){
            revert();
        }else{
            balanceOf[msg.sender] += ethWei;
            soldShitWei += ethWei;
            Transfer(this, msg.sender, 0);
            earnedEthWei += ethWei;
            bank1Val += halfEthWei;
            bank2Val += halfEthWei;
            nextRoundReserve = reserve - (ethWei * 2);
        }
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        require((_value == 0) || (balanceOf[msg.sender] >= allowance[msg.sender][_spender]));
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {

        allowance[_from][msg.sender] = safeSub(allowance[_from][msg.sender], _value);

        balanceOf[_to] = safeAdd(balanceOf[_to], _value);

        allowance[_from][msg.sender] = safeSub(allowance[_from][msg.sender], _value);

        Transfer(_from, _to, _value);

        return true;
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256 c) {
        require(b <= a);
        c = a - b;
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        require(c >= a);
    }
    function decreaseApproval (address _spender, uint _subtractedValue) public returns (bool success) {
        uint oldValue = allowance[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowance[msg.sender][_spender] = 0;
        } else {
            allowance[msg.sender][_spender] = sub(oldValue, _subtractedValue);
        }
        emit Approval(msg.sender, _spender, allowance[msg.sender][_spender]);
        return true;
    }
    function sub(uint256 a, uint256 b) internal pure returns (uint) {
        assert(b <= a);
        return a - b;
    }
    function withdrawEther() public {
        require((msg.sender == bank1) || (msg.sender == bank2));
        if (msg.sender == bank1){
            bank1.transfer(bank1Val);
            bank1Val = 0;
        } else if (msg.sender == bank2){
            bank2.transfer(bank2Val);
            bank2Val = 0;
        }
    }
    function stopIco() public onlyOwner {
        icoState = IcoState.ENDED;
    }
    function startIco() public onlyOwner {
        icoState = IcoState.IN_PROGRESS;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function increaseApproval (address _spender, uint _addedValue)
    public
    returns (bool success) {
        allowance[msg.sender][_spender] = safeAdd(allowance[msg.sender][_spender], _addedValue);
        Approval(msg.sender, _spender, allowance[msg.sender][_spender]);
        return true;
    }
    function setBank(address _bank1, address _bank2) public onlyOwner {
        require(bank1 == address(0));
        require(bank2 == address(0));
        require(_bank1 != address(0));
        require(_bank2 != address(0));

        bank1 = _bank1;
        bank2 = _bank2;

        balanceOf[_bank1] = 1000000000000000000;
        balanceOf[_bank2] = 1000000000000000000;
    }
}

