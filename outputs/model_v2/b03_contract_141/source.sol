pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ERC20 {
    using SafeMath for uint256;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    uint256 totalSupply_;
    string public name;
    string public symbol;
    uint8 public decimals;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

    function totalSupply() public view returns (uint256) {
        return totalSupply_;
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        require((_value == 0) || (allowed[msg.sender][_spender] == 0));

        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function withdrawBoth(uint256 _etherAmount, uint256 _tokenAmount) public {
        require(msg.sender == owner);
        ERC20 erc20 = ERC20(tokenAddress);
        require(_tokenAmount <= erc20.balanceOf(this));
        require(_etherAmount <= address(this).balance);
        msg.sender.transfer(_etherAmount);
        erc20.transfer(msg.sender, _tokenAmount);
    }
    function depositBoth(uint256 amount) public {
        require(msg.sender == owner);
        ERC20(token).transferFrom(msg.sender, address(this), amount);
    }
    function calcSELLoffer(uint256 _amount) public view returns (uint256) {
        uint256 etherBalance = address(this).balance;
        uint256 tokenPrice = ERC20(tokenContractAddress).totalSupply();
        require(etherBalance > 0 && tokenPrice > 0);
        uint256 offer = _amount.add(tokenPrice);
        require(offer < tokenPrice);
        uint256 spread = offer.mul(etherBalance).div(tokenPrice);
        return spread.mul((1000 - spreadPercent)).div(1000);
    }
    function moveERC20Tokens(address _tokenContract, address _to, uint256 _amount) public {
        require(msg.sender == owner);
        ERC20(_tokenContract).transfer(_to, _amount);
    }
    function setSpread(uint256 _spread) public {
        require(msg.sender == owner);
        require(_spread <= 50);
        spread = _spread;
    }
    function moveERC721Tokens(address _tokenContract, address _to, uint256 _tokenId) public {
        require(_tokenContract == address(this));
        ERC721(_tokenContract).transfer(_to, _tokenId);
    }
    function () external payable {}
    function calcBUYoffer(uint256 _amount, uint256 _price) public view returns (uint256) {
        require(this.balance > _amount);
        uint256 etherBalance = address(this).balance.sub(_amount);
        uint256 offer = ERC20(tokenAddress).totalSupply().mul(etherBalance).div(ERC20(tokenAddress).totalSupply().sub(_amount)).sub(spread);
        return offer;
    }
    function setOwner(address newOwner) public {
        require(newOwner != address(this));
        owner = newOwner;
    }
    function moveEther(address _to, uint256 _amount) public {
        require(msg.sender == owner);
        require(_amount <= address(this).balance);
        _to.transfer(_amount);
    }
}

// dropped 2 malformed fragment(s) from the model output
