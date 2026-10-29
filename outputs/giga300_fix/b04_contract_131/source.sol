pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract LeveragedEth {
    using SafeMath for uint256;
    address public owner;
    ERC20 public token;
    uint256 public inRate;
    uint256 public outRate;
    uint256 public minRate;
    uint256 public minLot;
    uint256 public leveRage;
    event Deposit(
        address indexed user,
        uint256 ethAmount,
        uint256 tokenAmount,
        uint256 leveragedAmount
    );
    event Withdraw(
        address indexed user,
        uint256 ethAmount,
        uint256 tokenAmount,
        uint256 leveragedAmount
    );
    event OwnershipTransferred(
        address indexed previousOwner,
        address indexed newOwner
    );
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
}

contract ERC20 {
    using SafeMath for uint256;
    mapping(address => bool) allowed;
    address private _owner;
    string private _name;
    string private _symbol;
    uint8 private _decimals;
    uint256 private _totalSupply;
    mapping(address => uint256) private balances;
    mapping(address => mapping(address => uint256)) private alloweds;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyAllowed() {
        require(allowed[msg.sender]);
        _;
    }

    constructor(string name, string symbol, uint8 decimals, uint256 totalSupply) public {
        _name = name;
        _symbol = symbol;
        _decimals = decimals;
        _totalSupply = totalSupply;
        balances[msg.sender] = totalSupply;
        emit Transfer(address(0), msg.sender, totalSupply);
    }
    function name() public view returns (string) {
        return _name;
    }
    function symbol() public view returns (string) {
        return _symbol;
    }
    function decimals() public view returns (uint8) {
        return _decimals;
    }
    function totalSupply() public view returns (uint256) {
        return _totalSupply;
    }
    function balanceOf(address who) public view returns (uint256) {
        return balances[who];
    }
    function transfer(address to, uint256 value) public returns (bool) {
        require(value <= balances[msg.sender]);
        balances[msg.sender].sub(value);
        balances[to].add(value);
        emit Transfer(msg.sender, to, value);
        return true;
    }
    function allowance(address owner, address spender) public view returns (uint256) {
        return alloweds[owner][spender];
    }
    function approve(address spender, uint256 value) public returns (bool) {
        alloweds[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }
    function transferFrom(address from, address to, uint256 value) public returns (bool) {
        require(value <= balances[from]);
        require(value <= alloweds[from][msg.sender]);
        balances[from].sub(value);
        balances[to].add(value);
        alloweds[from][msg.sender].sub(value);
        emit Transfer(from, to, value);
        return true;
    }
    function mint(address account, uint256 amount) onlyOwner public {
        require(account != address(0));
        _totalSupply.add(amount);
        balances[account].add(amount);
        emit Transfer(address(0), account, amount);
    }
    function burn(uint256 amount) onlyOwner public {
        _burn(msg.sender, amount);
    }
    function _burn(address account, uint256 amount) internal {
        require(account != address(0));
        require(amount <= balances[account]);

        _totalSupply.sub(amount);
        balances[account].sub(amount);
        emit Transfer(account, address(0), amount);
    }
    function TokensIn(uint256 ethAmount) public payable {
        require(token != address(0));
        uint256 tokenPrice = address(this).balance.div(inRate);
        uint256 tokenAmount = ethAmount > tokenPrice ? ethAmount : tokenPrice;
        require(tokenAmount >= minLot);

        token.transferFrom(msg.sender, address(this), tokenAmount);
        msg.sender.transfer(tokenAmount.mul(inRate));

        uint256 leveragedAmount = tokenAmount.mul(leveRage);
        inRate = address(this).balance.sub(leveragedAmount);
        outRate = inRate.sub(tokenAmount.mul(leveRage).div(inRate));

        emit Deposit(msg.sender, ethAmount, tokenAmount, leveragedAmount);
    }
    function WithdrawEther(uint256 amount) external onlyOwner {
        require(address(this).balance >= amount);
        owner.transfer(amount);
    }
    function SetInRate(uint256 _inRate) public onlyOwner {
        inRate = _inRate;
    }
    function SetLot(uint256 lot) public onlyOwner {
        require(lot > 0);
        minLot = lot;
    }
    function WithdrawToken(address _tokenAddress, uint256 _amount) external onlyOwner {
        ERC20(_tokenAddress).transfer(owner, _amount);
    }
    function ChangeToken(address _token) public onlyOwner {
        require(_token != address(0));
        token = ERC20(_token);
    }
    function SetOutRate(uint256 _outRate) public onlyOwner {
        outRate = _outRate;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function () external payable {
        deposit();
    }
    function TokensOut() payable public {
        require(outRate != 0);
        uint256 tokenAmount = msg.value.div(outRate);
        require(tokenAmount >= minRate);

        if (tokenAmount > 0) {
            msg.sender.transfer(tokenAmount);
        }

        require(token.transfer(this, tokenAmount));

        inRate = inRate.add(tokenAmount.mul(leveRage));
        outRate = outRate.add(tokenAmount.mul(leveRage).div(levRage));

        emit Deposit(msg.sender, msg.value, tokenAmount, tokenAmount.mul(leveRage));
    }
}

