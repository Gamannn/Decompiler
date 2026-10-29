pragma solidity ^0.4.24;

library SafeERC20 {

    function safeTransfer(
        ERC20Basic _token,
        address _to,
        uint256 _value
    )
        internal
    {
        require(_token.transfer(_to, _value));
    }

    function safeTransferFrom(
        ERC20 _token,
        address _from,
        address _to,
        uint256 _value
    )
        internal
    {
        require(_token.transferFrom(_from, _to, _value));
    }

    function safeApprove(
        ERC20 _token,
        address _spender,
        uint256 _value
    )
        internal
    {
        require(_token.approve(_spender, _value));
    }
}

contract ERC20Basic {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender)
        public view returns (uint256);

    function transferFrom(address from, address to, uint256 value)
        public returns (bool);

    function approve(address spender, uint256 value) public returns (bool);
    event Approval(
        address indexed owner,
        address indexed spender,
        uint256 value
    );
}

contract HodlVault {
    using SafeERC20 for ERC20;
    address public owner;
    address[] public hodlers;
    mapping (address => uint256) public indexOfHodler;
    mapping (address => uint256) public balanceOf;
    mapping (address => uint256) public lockedUntil;
    mapping (address => uint256) public lockedFor;
    ERC20 public party;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function partyTo(address _hodler) external {
        require(balanceOf[_hodler] > 0);
        uint256 amount = balanceOf[_hodler];
        balanceOf[_hodler] = 0;
        if (now < lockedUntil[_hodler]) {
            require(msg.sender == _hodler);
            uint256 reward = amount * 10 / 100;
            party.transfer(owner, reward);
            emit RewardPaid(_hodler, reward, now - lockedUntil[_hodler]);
            amount -= reward;
        }
        _hodler.transfer(amount);
        emit Withdrawal(_hodler, amount);
        removeHodler(_hodler);
        balanceOf[_hodler] = 0;
        lockedUntil[_hodler] = 0;
        lockedFor[_hodler] = 0;
    }
    function reclaimToken(ERC20Basic _token) external onlyOwner {
        uint256 tokenBalance = _token.balanceOf(this);
        _token.transfer(owner, tokenBalance);
    }
    function hodlersCount()
        public
        view
        returns (uint256)
    {
        return hodlers.length;
    }
    function get2(uint256 _index) external view returns (
        uint256 balance,
        uint256 until,
        uint256 forTime,
        uint256 nextBalance,
        uint256 nextUntil,
        uint256 nextForTime
    ) {
        require(_index < hodlers.length);
        balance = balanceOf[hodlers[_index]];
        until = lockedUntil[hodlers[_index]];
        forTime = lockedFor[hodlers[_index]];

        if (_index + 1 < hodlers.length) {
            nextBalance = balanceOf[hodlers[_index + 1]];
            nextUntil = lockedUntil[hodlers[_index + 1]];
            nextForTime = lockedFor[hodlers[_index + 1]];
        }
    }
    function hodlFor3y() external payable {
        hodl(3 years);
    }
    function hodlFor2y() external payable {
        hodl(2 years);
    }
    function hodlFor1y() external payable {
        hodl(1 years);
    }
    function hodl(uint256 _duration) private {
        if (indexOfHodler[msg.sender] == 0) {
            hodlers.push(msg.sender);
            indexOfHodler[msg.sender] = hodlers.length - 1;
        }
        balanceOf[msg.sender] += msg.value;
        if (_duration > 0) {
            require(lockedUntil[msg.sender] < now + _duration);
            lockedUntil[msg.sender] = now + _duration;
            lockedFor[msg.sender] = _duration;
        }
        emit Locked(msg.sender, msg.value);
    }
    function get1(uint256 _index)
        public
        view
        returns (
            uint256 amount,
            uint256 untilBlock,
            uint256 forBlocks,
            uint256 partyTokens
        )
    {
        require(_index < hodlers.length);
        address hodler = hodlers[_index];
        return (
            balanceOf[hodler],
            lockedUntil[hodler],
            lockedFor[hodler],
            partyTo[hodler]
        );
    }
    function get3(uint256 _index) external view returns (
        address hodler,
        uint256 balance,
        uint256 lockUntil,
        uint256 lockFor,
        uint256 partyBalance,
        uint256 partyAllowance
    ) {
        require(_index < hodlers.length);
        hodler = hodlers[_index];
        balance = balanceOf[hodler];
        lockUntil = lockedUntil[hodler];
        lockFor = lockedFor[hodler];

        partyBalance = party.balanceOf(hodler);
        partyAllowance = party.allowance(hodler, address(this));
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function () external payable {
        if (balanceOf[msg.sender] > 0) {
            withdraw();
        } else {
            deposit(0);
        }
    }
    function withdraw() internal {
        uint256 amount = balanceOf[msg.sender];
        require(amount > 0);
        balanceOf[msg.sender] = 0;
        indexOfHodler[msg.sender] = add(indexOfHodler[msg.sender], 1);
        emit Withdrawal(msg.sender, amount);
    }
    function deposit(uint256 _lockDuration) internal {
        balanceOf[msg.sender] += msg.value;
        if (_lockDuration > 0) {
            require(lockedUntil[msg.sender] < now + _lockDuration);
            lockedUntil[msg.sender] = now + _lockDuration;
            lockedFor[msg.sender] = _lockDuration;
        }
        hodlers = add(hodlers, msg.sender);
        indexOfHodler[msg.sender] = hodlers.length - 1;
        emit Deposit(msg.sender, msg.value);
    }
    function add(address[] storage arr, address el) internal returns (address[]) {
        arr.push(el);
        return arr;
    }
    function emit Deposit(address _sender, uint256 _amount) internal {
        emit Transfer(address(this), _sender, _amount);
    }
}

