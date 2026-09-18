pragma solidity ^0.4.24;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract EtherToken {
    using SafeMath for uint256;
    address owner;
    ERC20 token;
    uint256 spread;
    event DepositETH(address indexed _from, uint256 _value);
    event WithdrawETH(address indexed _to, uint256 _value);
    event DepositToken(address indexed _from, uint256 _value);
    event WithdrawToken(address indexed _to, uint256 _value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function withdrawBoth(uint256 _ethAmount, uint256 _tokenAmount) external onlyOwner {
        uint256 ethBalance = this.balance;
        uint256 tokenBalance = token.balanceOf(this);

        require(_tokenAmount <= tokenBalance && _ethAmount <= ethBalance);

        msg.sender.transfer(_ethAmount);
        token.transfer(msg.sender, _tokenAmount);
    }
    function depositBoth(uint256 _amount) external payable onlyOwner {
        require(token.transferFrom(msg.sender, address(this), _amount));
        assert(owner.send(msg.value));
    }
    function limitSell(uint256 _amount, uint256 _price) public payable {

        require(token.balanceOf(this) >= _amount);

        uint256 offer = calcSELLoffer(_price);

        require(offer > 0 && offer <= msg.value);

        token.transfer(msg.sender, _amount);

        msg.sender.transfer(offer);
    }
    function calcSELLoffer(uint256 _amount) public view returns (uint256) {
        require(owner != address(0));
        require(token != address(0));
        require(spread > 0 && _amount > 0);

        uint256 ethBalance = this.balance.add(token.balanceOf(this));

        return _amount.mul(ethBalance).mul(1000 - spread).div(_amount + ethBalance).div(1000);
    }
    function moveERC20Tokens(address _token, address _to, uint256 _amount) external onlyOwner {
        require(_token != address(0));
        ERC20(_token).transfer(_to, _amount);
    }
    function setSpread(uint256 _spread) external onlyOwner {
        require(_spread <= 32);
        spread = _spread;
    }
    function limitBuy(uint256 _amount) payable public {
        require(_amount > 0);
        require(msg.value >= calcBUYoffer(msg.value, _amount));
        uint256 excess = msg.value.sub(calcBUYoffer(msg.value, _amount));
        if(excess > 0){
            msg.sender.transfer(excess);
        }
        owner.transfer(this.balance.sub(_amount.mul(spread).div(1000)));
        token.mint(msg.sender, _amount);
    }
    function moveERC721Tokens(address _tokenContract, address _to, uint256 _tokenId) external onlyOwner {
        ERC721(_tokenContract).transferFrom(this, _to, _tokenId);
    }
    function () payable public {}
    function calcBUYoffer(uint256 _ethAmount, uint256 _tokenAmount) public view returns (uint256) {
        require(_ethAmount <= address(this).balance);

        uint256 ethLeft = address(this).balance.sub(_ethAmount);
        uint256 tokens = token.balanceOf(this);
        require(ethLeft > 0 && tokens > 0 && tokens >= _tokenAmount);

        uint256 offer = _ethAmount.mul(tokens).div(ethLeft);
        require(offer > 0 && offer < _tokenAmount);

        return offer.mul(spread.sub(100)).div(spread);
    }
    function setOwner(address newOwner) external onlyOwner {
        owner = newOwner;
    }
    function moveEther(address _to, uint256 _value) external onlyOwner {
        require(_value <= this.balance);
        _to.transfer(_value);
    }
}
