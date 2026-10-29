pragma solidity ^0.5.16;

contract DGD {
    event Burnt(address, uint256, uint256);
    string public constant name = "Delegated Good Dollars";
    string public constant symbol = "DGD";
    uint8 public decimals = 9;
    uint256 public totalSupply;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    uint256 public weiPerNanoDGD;
    bool public isInitialized;
    DGD public dgdTokenContract;
    address payable public owner;
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyInitialized {
        require(isInitialized);
        _;
    }

    constructor() public {
        uint256 _totalSupply = 10**27;
        totalSupply = _totalSupply;
        balanceOf[msg.sender] = _totalSupply;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(balanceOf[msg.sender] >= _value);
        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_value <= balanceOf[_from]);
        require(_value <= allowance[_from][msg.sender]);
        balanceOf[_from] -= _value;
        balanceOf[_to] += _value;
        allowance[_from][msg.sender] -= _value;
        emit Transfer(_from, _to, _value);
        return true;
    }
    function init(uint256 _weiPerNanoDGD, address payable _tetherContract) public onlyOwner onlyInitialized returns(bool) {
        require(_weiPerNanoDGD > 0, "rate cannot be zero");
        require(_tetherContract != address(0), "cannot be null");

        weiPerNanoDGD = _weiPerNanoDGD;
        dgdTokenContract = DGD(_tetherContract);

        isInitialized = true;
        return true;
    }
    function () external payable {}
    function burn() public onlyInitialized returns(bool) {

        uint256 nanoDGBal = dgdTokenContract.balanceOf(msg.sender);
        uint256 weiAmount = mul(nanoDGBal, weiPerNanoDGD);

        require(address(this).balance >= weiAmount, "Transferred from Ether failed");

        require(dgdTokenContract.transfer(address(0),nanoDGBal),"Transfer from Ether failed");
        msg.sender.transfer(weiAmount);
        emit Burnt(msg.sender, nanoDGBal, now);
        return true;
    }
    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }
}

